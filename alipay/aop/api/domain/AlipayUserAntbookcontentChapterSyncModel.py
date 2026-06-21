#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAntbookcontentChapterSyncModel(AlipayModel):
    book_id: Optional[str] = None
    chapter_free: Optional[str] = None
    chapter_id: Optional[str] = None
    content: Optional[str] = None
    create_time: Optional[str] = None
    last_audit_time: Optional[str] = None
    name: Optional[str] = None
    operate_type: Optional[str] = None
    shelves_time: Optional[str] = None
    sort_no: Optional[str] = None
    tag_list: Optional[str] = None
    text_format: Optional[str] = None
    update_time: Optional[str] = None
    volume_id: Optional[str] = None
    word_number: Optional[str] = None
