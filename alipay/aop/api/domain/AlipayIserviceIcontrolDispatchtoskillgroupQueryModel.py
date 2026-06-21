#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceIcontrolDispatchtoskillgroupQueryModel(AlipayModel):
    seat_id: Optional[str] = None
    seat_type: Optional[str] = None
    service_uniq_code: Optional[str] = None
    skill_group_id: Optional[str] = None
    skill_group_type: Optional[str] = None
    status: Optional[str] = None
