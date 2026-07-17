# app/routes.py
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Note
from datetime import datetime

# Initialize the Blueprint for application routes
bp = Blueprint('main', __name__)

@bp.route('/')
def dashboard():
    """Displays all notes, handles search routing, and splits notes into standard, pinned, and favorite views."""
    search_query = request.args.get('search', '').strip()
    
    try:
        if search_query:
            # Simple case-insensitive search through titles and content
            notes = Note.query.filter(
                (Note.title.like(f"%{search_query}%")) | 
                (Note.content.like(f"%{search_query}%"))
            ).order_by(Note.is_pinned.desc(), Note.updated_at.desc()).all()
        else:
            # Default view ordered by pinned status first, then newest updates
            notes = Note.query.order_by(Note.is_pinned.desc(), Note.updated_at.desc()).all()
            
        # Separate categorized lists to ease frontend rendering sections
        pinned_notes = [note for note in notes if note.is_pinned]
        favorite_notes = [note for note in notes if note.is_favorite and not note.is_pinned]
        regular_notes = [note for note in notes if not note.is_pinned and not note.is_favorite]
        
        return render_template(
            'dashboard.html', 
            pinned_notes=pinned_notes, 
            favorite_notes=favorite_notes,
            regular_notes=regular_notes,
            search_query=search_query,
            total_notes_count=len(notes)
        )
    except Exception as e:
        flash("An error occurred while loading your notes. Please try again.", "danger")
        return render_template('dashboard.html', pinned_notes=[], favorite_notes=[], regular_notes=[], search_query=search_query, total_notes_count=0)

@bp.route('/note/new', methods=['GET', 'POST'])
def create_note():
    """Handles the creation of a new note profile."""
    if request.method == 'POST':
        title = request.form.get('title', '').strip() or "Untitled Note"
        content = request.form.get('content', '').strip()
        
        try:
            new_note = Note(title=title, content=content)
            db.session.add(new_note)
            db.session.commit()
            flash("Note created successfully!", "success")
            return redirect(url_for('main.dashboard'))
        except Exception as e:
            db.session.rollback()
            flash("Failed to save note. Please ensure data is correct.", "danger")
            
    return render_template('note_form.html', note=None, title="Create Note")

@bp.route('/note/<int:note_id>/edit', methods=['GET', 'POST'])
def edit_note(note_id):
    """Handles updating title and body contents of an existing note."""
    note = Note.query.get_or_404(note_id)
    
    if request.method == 'POST':
        note.title = request.form.get('title', '').strip() or "Untitled Note"
        note.content = request.form.get('content', '').strip()
        note.updated_at = datetime.utcnow()
        
        try:
            db.session.commit()
            flash("Note updated successfully!", "success")
            return redirect(url_for('main.dashboard'))
        except Exception as e:
            db.session.rollback()
            flash("Failed to update note.", "danger")
            
    return render_template('note_form.html', note=note, title="Edit Note")

@bp.route('/note/<int:note_id>/delete', methods=['POST'])
def delete_note(note_id):
    """Deletes a note entirely from the database system."""
    note = Note.query.get_or_404(note_id)
    try:
        db.session.delete(note)
        db.session.commit()
        flash("Note deleted successfully.", "success")
    except Exception as e:
        db.session.rollback()
        flash("Could not delete the note at this time.", "danger")
        
    return redirect(url_for('main.dashboard'))

@bp.route('/note/<int:note_id>/toggle-pin', methods=['POST'])
def toggle_pin(note_id):
    """Quick toggle action to pin or unpin an item on the dashboard."""
    note = Note.query.get_or_404(note_id)
    try:
        note.is_pinned = not note.is_pinned
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        flash("Error tracking pin state change.", "danger")
        
    return redirect(url_for('main.dashboard'))

@bp.route('/note/<int:note_id>/toggle-favorite', methods=['POST'])
def toggle_favorite(note_id):
    """Quick toggle action to favorite or unfavorite a specific item."""
    note = Note.query.get_or_404(note_id)
    try:
        note.is_favorite = not note.is_favorite
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        flash("Error tracking favorite state change.", "danger")
        
    return redirect(url_for('main.dashboard'))