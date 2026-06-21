#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CardExtInfoDTO import CardExtInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardDataInfoDTO(AlipayModel):
    card_data_id: Optional[str] = None
    card_ext_info: Optional[List[CardExtInfoDTO]] = None
    card_introduce: Optional[str] = None
    card_key_words: Optional[str] = None
    card_level: Optional[str] = None
    card_logo: Optional[str] = None
    card_name: Optional[str] = None
    card_title: Optional[str] = None
    card_url: Optional[str] = None
    index: Optional[str] = None
    parent_card_id: Optional[str] = None
    parent_card_name: Optional[str] = None
