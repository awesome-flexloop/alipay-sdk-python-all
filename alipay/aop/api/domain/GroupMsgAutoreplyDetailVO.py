#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupMsgAutoreplyRuleVO import GroupMsgAutoreplyRuleVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupMsgAutoreplyDetailVO(AlipayModel):
    autoreply_id: Optional[str] = None
    global_valid: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    group_id_list: Optional[str] = None
    name: Optional[str] = None
    rule_config_list: Optional[List[GroupMsgAutoreplyRuleVO]] = None
    status: Optional[str] = None
