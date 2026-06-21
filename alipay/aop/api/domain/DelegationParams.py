#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DelegationParams(AlipayModel):
    delegation_desc: Optional[str] = None
    delegation_tag: Optional[str] = None
    external_delegation_id: Optional[str] = None
    max_total_amount: Optional[str] = None
    times_limit: Optional[str] = None
    times_timit: Optional[str] = None
    validity_end_time: Optional[str] = None
    validity_start_time: Optional[str] = None
