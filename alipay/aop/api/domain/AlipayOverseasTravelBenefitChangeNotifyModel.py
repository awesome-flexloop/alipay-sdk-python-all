#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BenefitDetailInfo import BenefitDetailInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelBenefitChangeNotifyModel(AlipayModel):
    acquirer_id: Optional[str] = None
    benefit_detail_info_list: Optional[List[BenefitDetailInfo]] = None
    psp_id: Optional[str] = None
