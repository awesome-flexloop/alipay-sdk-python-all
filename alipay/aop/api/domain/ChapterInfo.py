#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChapterInfo(AlipayModel):
    book_name: Optional[str] = None
    chapter_id: Optional[str] = None
    chapter_name: Optional[str] = None
    chapter_order: Optional[str] = None
    latest_audit_status: Optional[str] = None
    out_book_id: Optional[str] = None
    status: Optional[str] = None
