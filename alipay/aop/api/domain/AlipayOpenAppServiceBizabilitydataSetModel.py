#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BizAbilityData import BizAbilityData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppServiceBizabilitydataSetModel(AlipayModel):
    action: Optional[str] = None
    batch_no: Optional[str] = None
    category: Optional[str] = None
    data_list: Optional[List[BizAbilityData]] = None
    service_code: Optional[str] = None
    type: Optional[str] = None
