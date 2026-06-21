#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpBranchDetailInfo(AlipayModel):
    approval_date: Optional[str] = None
    name: Optional[str] = None
    old_name: Optional[str] = None
    register_organ: Optional[str] = None
    registration_state: Optional[str] = None
    registry_id: Optional[str] = None
    tyshxydm: Optional[str] = None
