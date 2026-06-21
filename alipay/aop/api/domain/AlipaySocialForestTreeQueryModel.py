#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialForestTreeQueryModel(AlipayModel):
    end_date: Optional[str] = None
    open_id: Optional[str] = None
    start_date: Optional[str] = None
    user_id: Optional[str] = None
