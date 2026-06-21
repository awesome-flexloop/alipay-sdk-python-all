#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BccEventDetail(AlipayModel):
    activity_id: Optional[str] = None
    complete_tag: Optional[str] = None
    contract_no: Optional[str] = None
    event_conent: Optional[str] = None
    event_day: Optional[str] = None
    event_type: Optional[str] = None
    gm_create: Optional[str] = None
    sign_principal_id: Optional[str] = None
    zm_role_id: Optional[str] = None
