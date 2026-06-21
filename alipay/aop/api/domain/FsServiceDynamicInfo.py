#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FsServiceDynamicInfo(AlipayModel):
    content_key: Optional[str] = None
    content_type: Optional[str] = None
    content_value: Optional[str] = None
    end_valid_date: Optional[str] = None
    start_valid_date: Optional[str] = None
