#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RcvApproverDto(AlipayModel):
    asset_manager: Optional[str] = None
    financial_review: Optional[str] = None
    financial_super: Optional[str] = None
    requester: Optional[str] = None
    requester_supervisor: Optional[str] = None
    specify_asset_manager: Optional[str] = None
    specify_requester: Optional[str] = None
