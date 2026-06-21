#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EventBacktrackingVO(AlipayModel):
    content_id: Optional[str] = None
    content_time: Optional[str] = None
    content_type: Optional[str] = None
    content_upload_time: Optional[str] = None
    detect_result: Optional[str] = None
    detect_status: Optional[str] = None
    file_url: Optional[str] = None
    out_content_id: Optional[str] = None
