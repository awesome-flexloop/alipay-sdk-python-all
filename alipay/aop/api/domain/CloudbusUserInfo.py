#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudbusUserInfo(AlipayModel):
    age_chrild: Optional[str] = None
    age_mider: Optional[str] = None
    age_older: Optional[str] = None
    age_youth: Optional[str] = None
    sex_man: Optional[str] = None
    sex_woman: Optional[str] = None
    w_officer: Optional[str] = None
    w_unofficer: Optional[str] = None
