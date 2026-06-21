#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityAssistantMsgContentVO import ActivityAssistantMsgContentVO
from alipay.aop.api.domain.BenefitAssistantMsgContentVO import BenefitAssistantMsgContentVO
from alipay.aop.api.domain.GoodsAssistantMsgContentVO import GoodsAssistantMsgContentVO
from alipay.aop.api.domain.RedPacketAssistantMsgContentVO import RedPacketAssistantMsgContentVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssistantMsgDetailVO(AlipayModel):
    activity_content: Optional[ActivityAssistantMsgContentVO] = None
    benefit_content: Optional[BenefitAssistantMsgContentVO] = None
    biz_type: Optional[str] = None
    content_id: Optional[str] = None
    gmt_published: Optional[str] = None
    goods_content: Optional[GoodsAssistantMsgContentVO] = None
    group_ids: Optional[str] = None
    name: Optional[str] = None
    red_packet_content: Optional[RedPacketAssistantMsgContentVO] = None
    status: Optional[str] = None
