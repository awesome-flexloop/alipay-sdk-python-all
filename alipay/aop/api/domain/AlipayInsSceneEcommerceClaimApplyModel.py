#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcomBuyerDTO import EcomBuyerDTO
from alipay.aop.api.domain.EcomItemDTO import EcomItemDTO
from alipay.aop.api.domain.EcomLogisticsOrderDTO import EcomLogisticsOrderDTO
from alipay.aop.api.domain.EcomOrderDTO import EcomOrderDTO
from alipay.aop.api.domain.EcomRefundDisputeDTO import EcomRefundDisputeDTO
from alipay.aop.api.domain.EcomSellerDTO import EcomSellerDTO
from alipay.aop.api.domain.InsOpenAttachmentDTO import InsOpenAttachmentDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEcommerceClaimApplyModel(AlipayModel):
    apply_amout: Optional[str] = None
    attachments: Optional[List[InsOpenAttachmentDTO]] = None
    buyer: Optional[EcomBuyerDTO] = None
    claim_pay_mode: Optional[str] = None
    claim_report_biz_info: Optional[str] = None
    item: Optional[EcomItemDTO] = None
    liability_no: Optional[str] = None
    order_dto: Optional[EcomOrderDTO] = None
    partner_org_id: Optional[str] = None
    policy_no: Optional[str] = None
    policy_no_list: Optional[str] = None
    refund_dispute: Optional[EcomRefundDisputeDTO] = None
    refund_logistics_order: Optional[EcomLogisticsOrderDTO] = None
    report_operator_type: Optional[str] = None
    report_out_biz_no: Optional[str] = None
    seller: Optional[EcomSellerDTO] = None
    source: Optional[str] = None
