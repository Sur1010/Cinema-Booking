"""init schema

Revision ID: 0001_init
Revises: 
Create Date: 2025-10-07 00:00:00.000000
"""

from alembic import op
import sqlalchemy as sa

revision = '0001_init'
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table(
        'rooms',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('rows', sa.Integer(), nullable=False, server_default=sa.text('10')),
        sa.Column('seats_per_row', sa.Integer(), nullable=False, server_default=sa.text('8')),
    )
    op.create_index('ix_rooms_name', 'rooms', ['name'], unique=True)

    op.create_table(
        'movies',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('title', sa.String(length=200), nullable=False),
        sa.Column('poster_url', sa.String(length=500), nullable=True),
        sa.Column('duration_min', sa.Integer(), nullable=True),
    )
    op.create_index('ix_movies_title', 'movies', ['title'], unique=False)

    op.create_table(
        'seats',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('room_id', sa.Integer(), sa.ForeignKey('rooms.id', ondelete='CASCADE'), nullable=False),
        sa.Column('row', sa.Integer(), nullable=False),
        sa.Column('number', sa.Integer(), nullable=False),
        sa.UniqueConstraint('room_id', 'row', 'number', name='uq_seat_room_row_num'),
    )
    op.create_index('ix_seats_room_id', 'seats', ['room_id'], unique=False)

    op.create_table(
        'shows',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('room_id', sa.Integer(), sa.ForeignKey('rooms.id', ondelete='CASCADE'), nullable=False),
        sa.Column('movie_id', sa.Integer(), sa.ForeignKey('movies.id', ondelete='CASCADE'), nullable=False),
        sa.Column('starts_at', sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index('ix_shows_room_id', 'shows', ['room_id'], unique=False)
    op.create_index('ix_shows_movie_id', 'shows', ['movie_id'], unique=False)
    op.create_index('ix_shows_starts_at', 'shows', ['starts_at'], unique=False)

    op.create_table(
        'bookings',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('show_id', sa.Integer(), sa.ForeignKey('shows.id', ondelete='CASCADE'), nullable=False),
        sa.Column('seat_id', sa.Integer(), sa.ForeignKey('seats.id', ondelete='CASCADE'), nullable=False),
        sa.Column('customer_name', sa.String(length=120), nullable=True),
        sa.Column('booked_at', sa.DateTime(timezone=True), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.UniqueConstraint('show_id', 'seat_id', name='uq_booking_show_seat'),
    )
    op.create_index('ix_bookings_show_id', 'bookings', ['show_id'], unique=False)
    op.create_index('ix_bookings_seat_id', 'bookings', ['seat_id'], unique=False)

def downgrade() -> None:
    op.drop_index('ix_bookings_seat_id', table_name='bookings')
    op.drop_index('ix_bookings_show_id', table_name='bookings')
    op.drop_table('bookings')
    op.drop_index('ix_shows_starts_at', table_name='shows')
    op.drop_index('ix_shows_movie_id', table_name='shows')
    op.drop_index('ix_shows_room_id', table_name='shows')
    op.drop_table('shows')
    op.drop_index('ix_seats_room_id', table_name='seats')
    op.drop_table('seats')
    op.drop_index('ix_movies_title', table_name='movies')
    op.drop_table('movies')
    op.drop_index('ix_rooms_name', table_name='rooms')
    op.drop_table('rooms')
