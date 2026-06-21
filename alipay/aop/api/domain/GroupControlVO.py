#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupControlActionVO import GroupControlActionVO
from alipay.aop.api.domain.GroupControlRuleVO import GroupControlRuleVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupControlVO(AlipayModel):
    action: Optional[GroupControlActionVO] = None
    global_valid: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    group_id_list: Optional[str] = None
    name: Optional[str] = None
    role_list: Optional[str] = None
    rule_id: Optional[str] = None
    rule_list: Optional[List[GroupControlRuleVO]] = None
    status: Optional[str] = None
