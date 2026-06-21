#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MerchantshopCommentResult(AlipayModel):
    comment: Optional[str] = None
    comment_time: Optional[str] = None
    face: Optional[str] = None
    imgs: Optional[str] = None
    nick_name: Optional[str] = None
    order_no: Optional[str] = None
    reply: Optional[str] = None
    reply_time: Optional[str] = None
    score: Optional[str] = None
    shop_id: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
