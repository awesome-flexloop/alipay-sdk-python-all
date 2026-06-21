#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserAnalysisData(AlipayModel):
    cancel_user_cnt: Optional[str] = None
    cumulate_user_cnt: Optional[str] = None
    date: Optional[str] = None
    grow_user_cnt: Optional[str] = None
    new_user_cnt: Optional[str] = None
