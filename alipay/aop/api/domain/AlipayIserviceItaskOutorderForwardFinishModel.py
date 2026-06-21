#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ForwardFeedbackOrderRequest import ForwardFeedbackOrderRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceItaskOutorderForwardFinishModel(AlipayModel):
    forward_feedback_order_request: Optional[ForwardFeedbackOrderRequest] = None
