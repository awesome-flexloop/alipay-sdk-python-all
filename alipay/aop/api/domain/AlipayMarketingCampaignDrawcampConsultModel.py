#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ConsultExtParams import ConsultExtParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignDrawcampConsultModel(AlipayModel):
    camp_id: Optional[str] = None
    ext_params: Optional[ConsultExtParams] = None
    open_id: Optional[str] = None
    prize_id_list: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
