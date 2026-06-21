#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CardUserInfo import CardUserInfo
from alipay.aop.api.domain.MerchantCard import MerchantCard
from alipay.aop.api.domain.MerchantMenber import MerchantMenber
from alipay.aop.api.domain.PaidOuterCardExtraInfoDTO import PaidOuterCardExtraInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCardOpenModel(AlipayModel):
    card_ext_info: Optional[MerchantCard] = None
    card_template_id: Optional[str] = None
    card_user_info: Optional[CardUserInfo] = None
    member_ext_info: Optional[MerchantMenber] = None
    open_card_channel: Optional[str] = None
    open_card_channel_id: Optional[str] = None
    out_serial_no: Optional[str] = None
    paid_outer_card_info: Optional[PaidOuterCardExtraInfoDTO] = None
