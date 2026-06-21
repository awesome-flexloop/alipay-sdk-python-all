#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContentErrorLine import ContentErrorLine
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ContentErrorDetai(AlipayModel):
    error_contents: Optional[List[ContentErrorLine]] = None
    unique_id: Optional[str] = None
