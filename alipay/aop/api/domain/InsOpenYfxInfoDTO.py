#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOpenYfxInfoDTO(AlipayModel):
    auction_picture_url: Optional[str] = None
    auction_title: Optional[str] = None
    biz_order_id: Optional[str] = None
    claim_apply_time: Optional[str] = None
    claim_expect_time: Optional[str] = None
    claim_fee: Optional[str] = None
    claim_in_account: Optional[str] = None
    claim_no: Optional[str] = None
    claim_refuse_code: Optional[str] = None
    claim_report_no: Optional[str] = None
    claim_status: Optional[str] = None
    first_claim_apply_time: Optional[str] = None
    issue_time: Optional[str] = None
    order_gmt_create: Optional[str] = None
    pay_time: Optional[str] = None
    policy_no: Optional[str] = None
    policy_status: Optional[str] = None
    premium: Optional[str] = None
    refund_goods_type: Optional[str] = None
    refund_id: Optional[str] = None
    refund_mail_no: Optional[str] = None
    refund_post_type: Optional[str] = None
    refund_status: Optional[str] = None
    sum_insured: Optional[str] = None
    yfx_type: Optional[str] = None
