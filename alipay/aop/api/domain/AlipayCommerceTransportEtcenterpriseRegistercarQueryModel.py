#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CarInfos import CarInfos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcenterpriseRegistercarQueryModel(AlipayModel):
    car_infos: Optional[List[CarInfos]] = None
    corp_id: Optional[str] = None
