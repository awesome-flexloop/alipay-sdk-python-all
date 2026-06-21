#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CardFrontTextDTO import CardFrontTextDTO
from alipay.aop.api.domain.MdCodeInfoDTO import MdCodeInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantCard(AlipayModel):
    balance: Optional[str] = None
    biz_card_no: Optional[str] = None
    custom_assets: Optional[str] = None
    external_card_no: Optional[str] = None
    front_image_id: Optional[str] = None
    front_text_list: Optional[List[CardFrontTextDTO]] = None
    level: Optional[str] = None
    mdcode_info: Optional[MdCodeInfoDTO] = None
    open_date: Optional[str] = None
    point: Optional[str] = None
    template_id: Optional[str] = None
    valid_date: Optional[str] = None
