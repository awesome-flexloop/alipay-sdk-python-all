#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssistantGoodsVO import AssistantGoodsVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsAssistantMsgContentVO(AlipayModel):
    goods_list: Optional[List[AssistantGoodsVO]] = None
    recommend_text: Optional[str] = None
