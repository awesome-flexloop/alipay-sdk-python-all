#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenePayParticipantBizParamDTO(AlipayModel):
    authorization_id: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    channel_id: Optional[str] = None
    city_traffic_industry_tag: Optional[str] = None
    out_card_no: Optional[str] = None
    user_name: Optional[str] = None
