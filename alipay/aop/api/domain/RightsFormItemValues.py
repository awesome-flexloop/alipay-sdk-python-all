#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LabelValue import LabelValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RightsFormItemValues(AlipayModel):
    crn: Optional[str] = None
    email: Optional[str] = None
    ep_name: Optional[str] = None
    legal_person: Optional[str] = None
    open_id: Optional[str] = None
    other_fields: Optional[List[LabelValue]] = None
    phone: Optional[str] = None
    submit_time: Optional[str] = None
    user_id: Optional[str] = None
