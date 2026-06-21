#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoSignflowsUrlQueryModel(AlipayModel):
    flow_id: Optional[str] = None
    org_third_party_user_id: Optional[str] = None
    third_party_user_id: Optional[str] = None
