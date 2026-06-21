#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundTransGroupfundsFundbillsQueryModel(AlipayModel):
    batch_no: Optional[str] = None
    current_user_id: Optional[str] = None
    ext_param: Optional[str] = None
    query_type: Optional[str] = None
    source: Optional[str] = None
