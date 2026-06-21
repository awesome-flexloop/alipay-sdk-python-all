#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ConsumerLoanTriggerActionExtInfo import ConsumerLoanTriggerActionExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceBillEventTriggerModel(AlipayModel):
    action_ext_info: Optional[ConsumerLoanTriggerActionExtInfo] = None
    bill_id_list: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
