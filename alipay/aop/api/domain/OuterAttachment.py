#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OuterAttachment(AlipayModel):
    attachment_type: Optional[str] = None
    file_key: Optional[str] = None
    file_url: Optional[str] = None
    validate_end_time: Optional[str] = None
    validate_start_time: Optional[str] = None
