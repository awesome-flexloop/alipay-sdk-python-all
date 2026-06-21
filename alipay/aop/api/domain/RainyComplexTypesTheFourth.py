#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RainyComplexTypesTheFourth(AlipayModel):
    idtye_open_id: Optional[str] = None
    idtype_user_id: Optional[str] = None
    json_open_id_json: Optional[str] = None
    json_user_id: Optional[str] = None
    open_id: Optional[str] = None
    tc_case: Optional[str] = None
    user_id: Optional[str] = None
