#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.McardNotifyMessage import McardNotifyMessage
from alipay.aop.api.domain.McardStylInfo import McardStylInfo
from alipay.aop.api.domain.MerchantCard import MerchantCard
from alipay.aop.api.domain.MerchantCardMsgInfo import MerchantCardMsgInfo
from alipay.aop.api.domain.PaidOuterCardExtraInfoDTO import PaidOuterCardExtraInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCardUpdateModel(AlipayModel):
    card_info: Optional[MerchantCard] = None
    ext_info: Optional[str] = None
    mcard_style_info: Optional[McardStylInfo] = None
    merchant_card_msg_info: Optional[MerchantCardMsgInfo] = None
    notify_messages: Optional[List[McardNotifyMessage]] = None
    occur_time: Optional[str] = None
    paid_outer_card_info: Optional[PaidOuterCardExtraInfoDTO] = None
    target_card_no: Optional[str] = None
    target_card_no_type: Optional[str] = None
