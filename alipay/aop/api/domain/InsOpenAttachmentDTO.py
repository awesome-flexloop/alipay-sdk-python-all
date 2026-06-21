#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOpenAttachmentDTO(AlipayModel):
    afts_file_id: Optional[str] = None
    biz_data: Optional[str] = None
    description: Optional[str] = None
    file_type: Optional[str] = None
    name: Optional[str] = None
    path: Optional[str] = None
    size: Optional[str] = None
    type: Optional[str] = None
