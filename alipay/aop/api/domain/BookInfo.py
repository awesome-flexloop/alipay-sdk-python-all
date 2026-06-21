#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BookInfo(AlipayModel):
    audit_reject_desc: Optional[str] = None
    book_name: Optional[str] = None
    latest_audit_status: Optional[str] = None
    out_book_id: Optional[str] = None
    status: Optional[str] = None
