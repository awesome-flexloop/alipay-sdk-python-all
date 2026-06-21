#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FxiaokeCreateOrUpdateLeadsPredictRecordItemRequest import FxiaokeCreateOrUpdateLeadsPredictRecordItemRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FxiaokeCreateLeadsParams(AlipayModel):
    actual_lead_party: Optional[str] = None
    ali_cloud_bpid_list: Optional[str] = None
    alicloud_settlement_mode: Optional[str] = None
    bid_type: Optional[str] = None
    cbm_work_no_list: Optional[str] = None
    cloud_platform_region: Optional[str] = None
    creator: Optional[str] = None
    crm_customer_id: Optional[str] = None
    crm_customer_industry: Optional[str] = None
    crm_customer_name: Optional[str] = None
    customer_id: Optional[str] = None
    deploy_platform: Optional[str] = None
    deploy_type: Optional[str] = None
    expect_bid_date: Optional[str] = None
    expect_sign_date: Optional[str] = None
    final_customer_sign_other_party_subject_id: Optional[str] = None
    final_customer_sign_other_party_subject_name: Optional[str] = None
    final_customer_sign_subject_id: Optional[str] = None
    final_customer_sign_subject_name: Optional[str] = None
    general_agent_cooperation_type: Optional[str] = None
    id: Optional[str] = None
    if_resource_pool: Optional[str] = None
    is_bid: Optional[str] = None
    is_issue_for_bid: Optional[str] = None
    leads_code: Optional[str] = None
    leads_deploy_resource_pedestals: Optional[str] = None
    leads_fee_model: Optional[str] = None
    leads_normandy: Optional[str] = None
    leads_other_cloud_pedestal: Optional[str] = None
    leads_other_partners: Optional[str] = None
    leads_other_partners_name: Optional[str] = None
    leads_product_type: Optional[str] = None
    leads_sale_channel: Optional[str] = None
    leads_sale_territory: Optional[str] = None
    leads_source_partner_id: Optional[str] = None
    ob_sign_other_party_subject_id: Optional[str] = None
    ob_sign_other_party_subject_name: Optional[str] = None
    other_partner_pid_list: Optional[str] = None
    other_party_sign_subject: Optional[str] = None
    other_party_sign_subject_id: Optional[str] = None
    our_sign_subject: Optional[str] = None
    partner_id: Optional[str] = None
    partner_name: Optional[str] = None
    predict_clusters_storage_capacity: Optional[str] = None
    predict_clusters_storage_unit: Optional[str] = None
    predict_clusters_units_count: Optional[str] = None
    predict_instance_core_count: Optional[str] = None
    product_family: Optional[str] = None
    project_name: Optional[str] = None
    project_phase: Optional[str] = None
    record_list: Optional[List[FxiaokeCreateOrUpdateLeadsPredictRecordItemRequest]] = None
    related_leads_id: Optional[str] = None
    resource_foundation: Optional[str] = None
    sign_path: Optional[str] = None
    sign_probability: Optional[str] = None
    sign_probability_year: Optional[str] = None
    site: Optional[str] = None
    software_subscription_years_expand_ten: Optional[str] = None
    source: Optional[str] = None
    type: Optional[str] = None
