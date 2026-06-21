#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContentErrorDetai import ContentErrorDetai
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentErrorInfo(AlipayModel):
    error_amount: Optional[str] = None
    error_details: Optional[List[ContentErrorDetai]] = None
