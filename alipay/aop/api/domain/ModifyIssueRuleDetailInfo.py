#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IssueRuleInfo import IssueRuleInfo
from alipay.aop.api.domain.ModifyIssueRuleInfo import ModifyIssueRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ModifyIssueRuleDetailInfo(AlipayModel):
    add_issue_rule_list: Optional[List[IssueRuleInfo]] = None
    delete_issue_rule_id_list: Optional[str] = None
    modify_issue_rule_list: Optional[ModifyIssueRuleInfo] = None
