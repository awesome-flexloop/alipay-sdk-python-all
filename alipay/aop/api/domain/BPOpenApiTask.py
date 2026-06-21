#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BPOpenApiTask(AlipayModel):
    deal_url: Optional[str] = None
    detail_url: Optional[str] = None
    display_name: Optional[str] = None
    gmt_operate: Optional[str] = None
    memo: Optional[str] = None
    name: Optional[str] = None
    operate: Optional[str] = None
    operate_transition: Optional[str] = None
    operator: Optional[str] = None
    operator_name: Optional[str] = None
    sign_type: Optional[str] = None
    state: Optional[str] = None
    type: Optional[str] = None
