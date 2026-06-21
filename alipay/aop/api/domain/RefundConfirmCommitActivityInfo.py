#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RefundConfirmCommitResult import RefundConfirmCommitResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RefundConfirmCommitActivityInfo(AlipayModel):
    activity_id: Optional[str] = None
    refund_confirm_commit_result_list: Optional[List[RefundConfirmCommitResult]] = None
