//! Contains the types used in the lexer implementation.

use serde::Serialize;

/// Defines the different keywords recognized by the lexer.
#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
#[serde(tag = "type", content = "data")]
pub enum Keyword {
    /// Return keyword, used for returning values from functions.
    Return,
    /// If keyword, used for conditional branching.
    If,
    /// Else keyword, used for alternative branching.
    Else,
    /// While keyword, used for looping constructs.
    While,
    /// Class keyword, used for defining classes.
    Class,
    /// Self keyword, used to refer to the current instance in class methods.
    Self_,
    /// Self type keyword, used to refer to the type of the current class.
    SelfType,
    /// Static keyword, used for marking class members as public.
    Static,
}

/// Defines the different kinds of tokens that can be recognized by the lexer. Each variant may
/// hold associated data relevant to that token type.
#[derive(Debug, Clone, PartialEq, Serialize)]
#[serde(tag = "type", content = "data")]
pub enum TokenKind {
    /// Represents an integer literal.
    Integer(i64),
    /// Represents a float literal.
    Float(f64),
    /// Represents a string literal.
    String(String),
    /// Represents a boolean literal. [true | false]
    Boolean(bool),
    /// +
    Plus,
    /// -
    Minus,
    /// *
    Asterisk,
    /// /
    Slash,
    /// (
    LeftParen,
    /// )
    RightParen,
    /// {
    LeftBrace,
    /// }
    RightBrace,
    /// <
    LeftAngle,
    /// >
    RightAngle,
    /// ,
    Comma,
    /// =
    Equals,
    /// ;
    Semicolon,
    /// >=
    GreaterThanOrEqual,
    /// <=
    LessThanOrEqual,
    /// ==
    EqualsEquals,
    /// !=
    NotEquals,
    /// ||
    Or,
    /// &&
    And,
    /// !
    Exclamation,
    /// .
    Dot,
    /// Represents an identifier.
    Identifier(String),
    /// Represents a keyword.
    Keyword(Keyword),
    /// Represents the end of the source code.
    EndOfFile,
}

/// Represents a token with its kind and position in the source code. The kind contains the value.
#[derive(Debug, Clone, PartialEq, Serialize)]
#[serde(tag = "type")]
pub struct Token {
    /// The kind (and potential value) of the token.
    pub kind: TokenKind,
    /// The start position of the token (line, column).
    pub start: (usize, usize),
    /// The end position of the token (line, column).
    pub end: (usize, usize),
}

impl Token {
    /// Creates a new token with the specified kind, line, and column.
    ///
    /// # Arguments
    ///
    /// * `kind` - The kind of the token.
    /// * `start` - The starting position of the token (line, column).
    /// * `end` - The ending position of the token (line, column).
    #[must_use]
    pub const fn new(kind: TokenKind, start: (usize, usize), end: (usize, usize)) -> Self {
        Self {
            kind,
            start,
            end: (end.0, end.1 - 1),
        }
    }

    /// Creates a new token that spans a single character at the specified line and column.
    ///
    /// # Arguments
    ///
    /// * `kind` - The kind of the token.
    /// * `line` - The line number where the token is located.
    /// * `column` - The column number where the token is located.
    #[must_use]
    pub const fn single(kind: TokenKind, line: usize, column: usize) -> Self {
        Self {
            kind,
            start: (line, column),
            end: (line, column),
        }
    }
}
