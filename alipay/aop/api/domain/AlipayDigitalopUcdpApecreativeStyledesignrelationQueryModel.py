#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalopUcdpApecreativeStyledesignrelationQueryModel(AlipayModel):
    design_id: Optional[str] = None
    page_number: Optional[str] = None
    page_size: Optional[str] = None
    profession: Optional[str] = None
    project_id: Optional[str] = None
