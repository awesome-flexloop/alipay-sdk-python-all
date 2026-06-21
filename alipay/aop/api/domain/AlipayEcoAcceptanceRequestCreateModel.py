#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoAcceptanceRequestCreateModel(AlipayModel):
    accetor_id: Optional[str] = None
    accetor_nick: Optional[str] = None
    accetor_user_type: Optional[str] = None
    case_id: Optional[str] = None
    params: Optional[str] = None
    task_id: Optional[str] = None
