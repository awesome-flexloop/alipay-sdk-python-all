#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmRobotVoteSubmitModel(AlipayModel):
    chat_uuid: Optional[str] = None
    session_id: Optional[str] = None
    vote_type: Optional[str] = None
