#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceUsersQueryModel(AlipayModel):
    open_id: Optional[str] = None
    query_token: Optional[str] = None
    relation_type: Optional[str] = None
    uid: Optional[str] = None
    user_token: Optional[str] = None
