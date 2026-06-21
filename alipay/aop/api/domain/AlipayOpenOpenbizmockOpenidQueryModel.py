#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OpenidComplex import OpenidComplex
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOpenbizmockOpenidQueryModel(AlipayModel):
    json: Optional[OpenidComplex] = None
    open_id: Optional[str] = None
    uid: Optional[str] = None
