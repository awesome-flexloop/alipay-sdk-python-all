#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityDataInfoSecuritydataQueryModel(AlipayModel):
    biz_id: Optional[str] = None
    ext: Optional[str] = None
    subject: Optional[str] = None
    system_name: Optional[str] = None
    type: Optional[str] = None
