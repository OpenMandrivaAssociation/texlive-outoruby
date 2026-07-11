%global tl_name outoruby
%global tl_revision 74638

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.0.1
Release:	%{tl_revision}.1
Summary:	Ruby with line break support for Japanese text
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/outoruby
License:	gpl3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/outoruby.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/outoruby.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/outoruby.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(pxrubrica)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides the \outoruby command, which supports line breaks
when typesetting ruby anotations. It automatically switches between
appropriate ruby forms at the beginning and the end of lines according
to JIS X 4051 and JLReq. This package depends on pxrubrica and supports
any engine that is supported by that package.

