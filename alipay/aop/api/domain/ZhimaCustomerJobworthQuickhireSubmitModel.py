#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerJobworthQuickhireSubmitModel(AlipayModel):
    age: Optional[str] = None
    contact_no: Optional[str] = None
    deliver_id: Optional[str] = None
    deliver_time: Optional[str] = None
    deliver_type: Optional[str] = None
    gender: Optional[str] = None
    identity: Optional[str] = None
    open_id: Optional[str] = None
    recruit_code_id: Optional[str] = None
    service_id: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
