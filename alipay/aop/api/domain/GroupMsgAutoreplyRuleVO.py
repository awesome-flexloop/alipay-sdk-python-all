#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GroupMsgAutoreplyActionConfigVO import GroupMsgAutoreplyActionConfigVO
from alipay.aop.api.domain.GroupMsgAutoreplyTriggerRuleVO import GroupMsgAutoreplyTriggerRuleVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupMsgAutoreplyRuleVO(AlipayModel):
    action_config: Optional[GroupMsgAutoreplyActionConfigVO] = None
    trigger_rule: Optional[GroupMsgAutoreplyTriggerRuleVO] = None
