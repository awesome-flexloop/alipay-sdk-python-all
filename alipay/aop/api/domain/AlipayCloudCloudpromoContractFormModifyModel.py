#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentContractViewVO import RentContractViewVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoContractFormModifyModel(AlipayModel):
    customer_id: Optional[str] = None
    data: Optional[RentContractViewVO] = None
    session_id: Optional[str] = None
    source_id: Optional[str] = None
