#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DetectResult import DetectResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceContentDTO(AlipayModel):
    content_id: Optional[str] = None
    content_time: Optional[str] = None
    content_type: Optional[str] = None
    content_upload_time: Optional[str] = None
    detect_results: Optional[List[DetectResult]] = None
    file_url: Optional[str] = None
    out_content_id: Optional[str] = None
