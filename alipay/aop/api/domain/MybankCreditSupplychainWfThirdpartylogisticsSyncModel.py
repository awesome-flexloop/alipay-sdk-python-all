#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LendingDataList import LendingDataList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainWfThirdpartylogisticsSyncModel(AlipayModel):
    customer_id: Optional[str] = None
    lending_data_list: Optional[List[LendingDataList]] = None
    request_id: Optional[str] = None
