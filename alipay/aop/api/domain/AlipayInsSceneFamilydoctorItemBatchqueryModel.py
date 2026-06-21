#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneFamilydoctorItemBatchqueryModel(AlipayModel):
    ant_ser_contract_no: Optional[str] = None
    disease_name_list: Optional[str] = None
    emergency: Optional[str] = None
    general_name_list: Optional[str] = None
