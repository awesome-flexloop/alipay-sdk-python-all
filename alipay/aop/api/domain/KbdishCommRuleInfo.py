#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishCommRuleShowInfo import KbdishCommRuleShowInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishCommRuleInfo(AlipayModel):
    biz_id: Optional[str] = None
    comm_group_id: Optional[str] = None
    create_user: Optional[str] = None
    group_detail_id: Optional[str] = None
    merchant_id: Optional[str] = None
    rule_id: Optional[str] = None
    rule_type: Optional[str] = None
    show_rule_list: Optional[List[KbdishCommRuleShowInfo]] = None
    syn_type: Optional[str] = None
    update_user: Optional[str] = None
