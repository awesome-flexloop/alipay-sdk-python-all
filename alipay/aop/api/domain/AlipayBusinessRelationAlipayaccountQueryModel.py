#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessRelationAlipayaccountQueryModel(AlipayModel):
    mall_pid: Optional[str] = None
    shopmember_pid: Optional[str] = None
