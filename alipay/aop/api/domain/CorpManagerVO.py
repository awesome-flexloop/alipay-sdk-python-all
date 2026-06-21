#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CorpManagerVO(AlipayModel):
    appoint_dt: Optional[str] = None
    manager_name: Optional[str] = None
    manager_name_en: Optional[str] = None
    position_tp_code: Optional[str] = None
    resignation_dt: Optional[str] = None
