#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CouponMsgVO import CouponMsgVO
from alipay.aop.api.domain.GoodsMsgVO import GoodsMsgVO
from alipay.aop.api.domain.ImageMsgVO import ImageMsgVO
from alipay.aop.api.domain.ImageTextMsgVO import ImageTextMsgVO
from alipay.aop.api.domain.LinkMsgVO import LinkMsgVO
from alipay.aop.api.domain.RedPacketMsgVO import RedPacketMsgVO
from alipay.aop.api.domain.TextMsgVO import TextMsgVO
from alipay.aop.api.domain.TinyAppMsgVO import TinyAppMsgVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupMessageVO(AlipayModel):
    coupon_msg_content: Optional[CouponMsgVO] = None
    goods_msg_content: Optional[GoodsMsgVO] = None
    image_msg_content: Optional[ImageMsgVO] = None
    image_text_msg_content: Optional[ImageTextMsgVO] = None
    link_msg_content: Optional[LinkMsgVO] = None
    msg_type: Optional[str] = None
    red_packet_msg_content: Optional[RedPacketMsgVO] = None
    text_msg_content: Optional[TextMsgVO] = None
    tiny_app_msg_content: Optional[TinyAppMsgVO] = None
