#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmSwAttachmentCreateModel(AlipayModel):
    category_id: Optional[str] = None
    full_name: Optional[str] = None
    library_id: Optional[str] = None
    security: Optional[str] = None
    title: Optional[str] = None
    url: Optional[str] = None
