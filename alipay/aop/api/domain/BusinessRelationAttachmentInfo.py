#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessRelationAttachmentInfo(AlipayModel):
    attachment_type: Optional[str] = None
    image_id: Optional[str] = None
    invalid_time: Optional[str] = None
    valid_time: Optional[str] = None
