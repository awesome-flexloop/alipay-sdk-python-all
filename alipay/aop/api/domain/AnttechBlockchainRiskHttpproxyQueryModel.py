#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainRiskHttpproxyQueryModel(AlipayModel):
    char_set: Optional[str] = None
    content_type: Optional[str] = None
    data: Optional[str] = None
    headers: Optional[str] = None
    http_method: Optional[str] = None
    params: Optional[str] = None
    url: Optional[str] = None
