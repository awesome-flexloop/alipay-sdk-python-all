#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FinAdditionArgs import FinAdditionArgs
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinSessionDetail(AlipayModel):
    additional_args: Optional[FinAdditionArgs] = None
    identity_id: Optional[str] = None
    last_active_time: Optional[str] = None
    session_id: Optional[str] = None
    session_title: Optional[str] = None
