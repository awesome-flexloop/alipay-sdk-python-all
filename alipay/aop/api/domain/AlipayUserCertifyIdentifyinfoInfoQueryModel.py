#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserCertifyIdentifyinfoInfoQueryModel(AlipayModel):
    query_type: Optional[str] = None
    query_value: Optional[str] = None
