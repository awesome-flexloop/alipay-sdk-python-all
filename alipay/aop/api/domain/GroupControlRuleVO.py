#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupControlRuleVO(AlipayModel):
    app_id_list: Optional[str] = None
    check_position_list: Optional[str] = None
    domain_name_white_list: Optional[str] = None
    key_word_list: Optional[str] = None
    msg_type_list: Optional[str] = None
    rule_type: Optional[str] = None
    time_limit: Optional[str] = None
    total_msg_limit: Optional[str] = None
